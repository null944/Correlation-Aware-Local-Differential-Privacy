
% ---------- Font ----------
FONT_NAME  = 'Times New Roman';
%LABEL_FS   = 28;
LABEL_FS   = 22;
%AXIS_FS   = LABEL_FS - 4;
AXIS_FS = 20
%LEGEND_FS = LABEL_FS - 2;
LEGEND_FS = 18;
%TITLE_FS  = LABEL_FS + 2;
TITLE_FS  = 24;
% ---------- Line ----------
LINE_WIDTH  = 2;
%MARKER_SIZE = 20;
MARKER_SIZE = 14;

% ---------- Colors ----------
COLOR_GRR  = [0.6235, 0, 0];
COLOR_AGRR = [0.0, 0.227, 0.459];

% ---------- Layout ----------
y_offset = 0.3;

% ---------- X ticks ----------
XTICKS = 0:0.1:1.5;
XTICK_LABELS = {'0','','','','','0.5','','','','','1','','','','','1.5'};

%% ==========================================================
% Data
%% ==========================================================

epsilon = [0.1, 0.2, 0.4, 0.8, 1.2, 1.5];

MSE_GRR1 = [0.1965842,0.0447661,0.0090986,0.0015148,0.0004247,0.0001923];
MSE_GRR2 = [0.031760556705193,0.007218287648707,0.001515723892598,...
            0.000234730960747,0.000067819512593,0.000031017595751];

MSE_AGRR1 = [0,0,0,0,0,0];
MSE_AGRR2 = [0.000015189061620,0.000002480891711,0.000000269088775,...
             0.000000000411993,0.000000000160937,0.000000000073248];

%% ==========================================================
% Figure
%% ==========================================================

figure;

%% ================= (a) Adult Dataset =================
subplot(1,2,1);


pos = get(gca,'Position');
set(gca,'Position',[pos(1)+0.1, pos(2)+y_offset,...
                    0.236220472440945,0.332753710261639]);

h1 = plot(epsilon,MSE_GRR1,'-o',...
    'Color',COLOR_GRR,'DisplayName','GRR');
hold on;

h2 = plot(epsilon,MSE_AGRR1,'-s',...
    'Color',COLOR_AGRR,'DisplayName','AGRR');

set(gca,'FontName',FONT_NAME);
set(gca,'FontSize',AXIS_FS);

xlabel('Privacy Budget $\epsilon$',...
    'Interpreter','latex','FontSize',LABEL_FS);
ylabel('Mean Square Error','FontSize',LABEL_FS);

grid on;
box on;

legend show;
legend('Location','NorthEast','FontSize',LEGEND_FS);

xticks(XTICKS);
xticklabels(XTICK_LABELS);
set(gca,'XTickLabelRotation',0);

set(h1,'LineWidth',LINE_WIDTH,'MarkerSize',MARKER_SIZE);
set(h2,'LineWidth',LINE_WIDTH,'MarkerSize',MARKER_SIZE);

y_max = max([max(MSE_GRR1), max(MSE_AGRR1)]);
y_upper = y_max * 1.1;
ylim([0, y_upper]);

text(0.75,-0.06,'(a) Adult Dataset',...
    'HorizontalAlignment','center',...
    'FontSize',TITLE_FS,...
    'FontWeight','bold',...
    'FontName',FONT_NAME);

%% ================= (b) Diabetes Dataset =================
subplot(1,2,2);

pos = get(gca,'Position');
set(gca,'Position',[pos(1), pos(2)+y_offset,...
                    0.236220472440945,0.332753710261639]);

h1 = plot(epsilon,MSE_GRR2,'-o',...
    'Color',COLOR_GRR,'DisplayName','GRR');
hold on;

h2 = plot(epsilon,MSE_AGRR2,'-s',...
    'Color',COLOR_AGRR,'DisplayName','AGRR');

set(gca,'FontName',FONT_NAME);
set(gca,'FontSize',AXIS_FS);

xlabel('Privacy Budget $\epsilon$',...
    'Interpreter','latex','FontSize',LABEL_FS);
ylabel('Mean Square Error','FontSize',LABEL_FS);

grid on;
box on;

legend show;
legend('Location','NorthEast','FontSize',LEGEND_FS);

xticks(XTICKS);
xticklabels(XTICK_LABELS);
set(gca,'XTickLabelRotation',0);

set(h1,'LineWidth',LINE_WIDTH,'MarkerSize',MARKER_SIZE);
set(h2,'LineWidth',LINE_WIDTH,'MarkerSize',MARKER_SIZE);


y_max = max([max(MSE_GRR1), max(MSE_AGRR1)]);
y_upper = y_max * 1.1;
ylim([0, 0.04]); 
%yticks(0:0.01:0.035);
%yticklabels({'0','0.01','0.02','0.03','0.035'});
%ylim([0 0.035]);

text(0.75,-0.011,'(b) Diabetes Dataset',...
    'HorizontalAlignment','center',...
    'FontWeight','bold',...
    'FontSize',TITLE_FS,...
    'FontName',FONT_NAME);